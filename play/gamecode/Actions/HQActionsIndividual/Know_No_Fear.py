async def know_no_fear(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.action_object.chosen_first_card:
        if game_update_string[1] == primary_player.get_number():
            if primary_player.get_card_type_given_pos(-2, unit_pos) == "Army":
                if primary_player.check_if_faction_given_pos(-2, unit_pos, "Space Marines", own_event=True):
                    self.action_object.chosen_first_card = True
                    self.action_object.position_of_actioned_card = (-2, unit_pos)
                    primary_player.set_aiming_reticle_in_play(-2, unit_pos, "blue")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not a Space Marines army unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
