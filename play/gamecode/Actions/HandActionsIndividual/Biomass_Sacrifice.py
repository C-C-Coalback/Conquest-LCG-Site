async def biomass_sacrifice(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if card.get_is_unit():
        primary_player.discard_card_from_hand(int(game_update_string[2]))
        primary_player.add_resources(1)
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not an army unit.")
