async def squiggify(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == "1":
        player_being_hit = self.p1
    else:
        player_being_hit = self.p2
    if not player_being_hit.get_card_given_pos(planet_pos, unit_pos).check_for_a_trait(
            "Vehicle", player_being_hit.etekh_trait) and \
            player_being_hit.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
        can_continue = True
        possible_interrupts = []
        if player_owning_card.name_player == primary_player.name_player:
            possible_interrupts = secondary_player.intercept_check()
        if player_owning_card.name_player == secondary_player.name_player:
            possible_interrupts = secondary_player.interrupt_cancel_target_check(
                planet_pos, unit_pos, intercept_possible=True, event=True)
            if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                can_continue = False
                await self.send_update_message("Immune to enemy card abilities.")
            elif secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
                can_continue = False
                await self.send_update_message("Immune to enemy events.")
        if possible_interrupts and can_continue:
            can_continue = False
            await self.send_update_message("Some sort of interrupt may be used.")
            self.choices_available = possible_interrupts
            self.choices_available.insert(0, "No Interrupt")
            self.name_player_making_choices = secondary_player.name_player
            self.choice_context = "Interrupt Effect?"
            self.nullified_card_name = self.action_object.action_chosen
            self.cost_card_nullified = 0
            self.nullify_string = "/".join(game_update_string)
            self.first_player_nullified = primary_player.name_player
            self.nullify_context = "Event Action"
        if can_continue:
            player_being_hit.get_card_given_pos(planet_pos, unit_pos).extra_traits_eop += "Squig"
            player_being_hit.set_blanked_given_pos(planet_pos, unit_pos)
            player_being_hit.get_card_given_pos(planet_pos, unit_pos).attack_set_eop = 1
            primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
            name_card = player_being_hit.get_name_given_pos(planet_pos, unit_pos)
            await self.send_update_message(
                name_card + " got Squiggified!"
            )
            primary_player.aiming_reticle_coords_hand = None
            primary_player.resolve_played_any_event()
            self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Squiggify can only target non-Vehicle army units.")
