async def mind_war(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    psyker_present = False
    for i in range(primary_player.count_units_at_planet(planet_pos)):
        if primary_player.check_for_trait_given_pos(planet_pos, i, "Psyker") and \
                primary_player.get_card_type_given_pos(planet_pos, i) == "Army":
            psyker_present = True
    if psyker_present:
        if game_update_string[1] == "1":
            player_returning = self.p1
        else:
            player_returning = self.p2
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
            card = player_returning.get_card_given_pos(planet_pos, unit_pos)
            if card.get_card_type() == "Army":
                if not card.check_for_a_trait("Elite"):
                    player_owning_card.exhaust_given_pos(planet_pos, unit_pos, card_effect=True)
                    primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
                    primary_player.aiming_reticle_coords_hand = None
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is an Elite unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "No Psyker army unit is present.")
