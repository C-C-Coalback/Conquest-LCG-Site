async def preemptive_barrage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if self.action_object.misc_target_planet == -1 or self.action_object.misc_target_planet == planet_pos:
            if primary_player.check_if_faction_given_pos(planet_pos, unit_pos, "Astra Militarum", own_event=True):
                card_chosen.ranged_eop = True
                self.action_object.misc_target_planet = planet_pos
                self.action_object.misc_counter -= 1
                await self.send_update_message(str(self.action_object.misc_counter) + " uses left")
                if self.action_object.misc_counter == 0:
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an Astra Militarum unit.")
