async def searing_brand(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == "1":
        player_being_hit = self.p1
    else:
        player_being_hit = self.p2
    if primary_player.check_for_warlord(planet_pos, True, primary_player.name_player):
        if player_being_hit.get_card_type_given_pos(planet_pos, unit_pos) != "Warlord":
            if player_being_hit.name_player == secondary_player.name_player:
                can_continue = True
                possible_interrupts = []
                if player_owning_card.name_player == primary_player.name_player:
                    possible_interrupts = secondary_player.intercept_check()
                if player_owning_card.name_player == secondary_player.name_player:
                    possible_interrupts = secondary_player.interrupt_cancel_target_check(
                        planet_pos, unit_pos, intercept_possible=True, context="Searing Brand", event=True)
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
                    if player_being_hit.get_card_given_pos(planet_pos, unit_pos).get_card_type() != "Warlord":
                        self.queue_special_damage_begins_sound()
                        primary_player.discard_card_name_from_hand("Searing Brand")
                        primary_player.aiming_reticle_coords_hand = None
                        player_being_hit.assign_damage_to_pos(planet_pos, unit_pos, 3, preventable=False,
                                                              by_enemy_unit=False)
                        await primary_player.dark_eldar_event_played()
                        primary_player.torture_event_played("Searing Brand")
                        primary_player.resolve_played_any_event()
                        self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is a warlord unit.")
