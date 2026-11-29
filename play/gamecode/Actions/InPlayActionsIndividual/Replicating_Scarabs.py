async def replicating_scarabs(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if planet_pos == self.action_object.position_of_actioned_card[0]:
        if player_owning_card.get_faction_given_pos(planet_pos, unit_pos) == "Necrons":
            if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                player_owning_card.remove_damage_from_pos(planet_pos, unit_pos, 1, healing=True)
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Necrons unit.")
