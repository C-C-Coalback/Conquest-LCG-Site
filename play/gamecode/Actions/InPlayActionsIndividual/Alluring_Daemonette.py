async def alluring_daemonette(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Cultist"):
                if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                    self.action_object.chosen_first_card = True
                    og_pla, og_pos = self.action_object.position_of_actioned_card
                    if og_pla == planet_pos:
                        if og_pos > unit_pos:
                            self.action_object.position_of_actioned_card = (og_pla, og_pos - 1)
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Cultist unit.")
    elif game_update_string[1] == secondary_player.get_number():
        og_pla, og_pos = self.action_object.position_of_actioned_card
        if abs(og_pla - planet_pos) == 1:
            if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                can_continue = True
                if self.slumbering_gardens_enabled:
                    if secondary_player.search_card_in_hq("Slumbering Gardens", ready_relevant=True):
                        can_continue = False
                        await self.send_update_message("Some sort of interrupt may be used.")
                        self.choices_available = ["Slumbering Gardens"]
                        self.choices_available.insert(0, "No Interrupt")
                        self.name_player_making_choices = secondary_player.name_player
                        self.choice_context = "Interrupt Effect?"
                        self.nullified_card_name = self.action_object.action_chosen
                        self.cost_card_nullified = 0
                        self.nullify_string = "/".join(game_update_string)
                        self.first_player_nullified = primary_player.name_player
                        self.nullify_context = "In Play Action"
                if can_continue:
                    secondary_player.move_unit_to_planet(planet_pos, unit_pos, og_pla)
                    primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                    self.mask_jain_zar_check_actions(primary_player, secondary_player)
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
