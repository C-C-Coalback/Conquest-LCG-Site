async def hate(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == "1":
        player_being_hit = self.p1
    else:
        player_being_hit = self.p2
    can_continue = False
    if player_being_hit.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
        if primary_player.resources >= player_being_hit.get_cost_given_pos(-2, unit_pos) and \
                primary_player.enslaved_faction == player_being_hit.get_faction_given_pos(-2, unit_pos):
            can_continue = True
            if player_being_hit.name_player == secondary_player.name_player:
                possible_interrupts = secondary_player.interrupt_cancel_target_check(-2, unit_pos, event=True)
                if possible_interrupts:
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
                    self.nullify_context = "In Play Action"
        if can_continue:
            primary_player.spend_resources(player_being_hit.get_cost_given_pos(-2, unit_pos))
            player_being_hit.destroy_card_in_hq(unit_pos)
            if not primary_player.harbinger_of_eternity_active:
                primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
                primary_player.aiming_reticle_coords_hand = None
            primary_player.resolve_played_any_event()
            self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not an army unit.")
